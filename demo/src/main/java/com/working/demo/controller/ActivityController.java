package com.working.demo.controller;

import com.working.demo.annotation.GlobalInterceptor;
import com.working.demo.entity.dto.TokenUserDTO;
import com.working.demo.entity.dto.activity.ActivityCancelDTO;
import com.working.demo.entity.dto.activity.ActivityRegisterDTO;
import com.working.demo.entity.vo.ResponseVO;
import com.working.demo.service.ActivityRegistrationService;
import com.working.demo.service.ActivityService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.working.demo.utils.StringTools;

import javax.annotation.Resource;

@RestController
@RequestMapping("/activity")
public class ActivityController extends ABaseController {

    @Resource
    private ActivityRegistrationService activityRegistrationService;

    @Resource
    private ActivityService activityService;

    @GetMapping("/list")
    public ResponseVO list(Integer limit, String keyword, String status) {
        return getSuccessResponseVO(activityService.list(limit, keyword, status));
    }

    @GetMapping("/detail")
    public ResponseVO detail(String activityId,
                             @RequestHeader(value = "Authorization", required = false) String token) {
        return getSuccessResponseVO(activityService.detail(activityId, parseUserId(token)));
    }

    @GlobalInterceptor(checkLogin = true)
    @PostMapping("/register")
    public ResponseVO register(@Valid @RequestBody ActivityRegisterDTO registerDTO) {
        return getSuccessResponseVO(activityRegistrationService.register(getLoginUserId(), registerDTO));
    }

    @GlobalInterceptor(checkLogin = true)
    @PostMapping("/cancel")
    public ResponseVO cancel(@Valid @RequestBody ActivityCancelDTO cancelDTO) {
        return getSuccessResponseVO(activityRegistrationService.cancel(getLoginUserId(), cancelDTO));
    }

    @GlobalInterceptor(checkLogin = true)
    @GetMapping("/registrations")
    public ResponseVO registrations() {
        return getSuccessResponseVO(activityRegistrationService.listByUserId(getLoginUserId()));
    }

    private Integer parseUserId(String token) {
        if (StringTools.isEmpty(token)) {
            return null;
        }
        if (token.startsWith("Bearer ")) {
            token = token.substring(7);
        }
        return Integer.valueOf(TokenUserDTO.parseToken(token));
    }
}
