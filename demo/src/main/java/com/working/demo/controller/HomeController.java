package com.working.demo.controller;

import com.working.demo.entity.vo.ResponseVO;
import com.working.demo.service.HomeService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import javax.annotation.Resource;

@RestController
@RequestMapping("/home")
public class HomeController extends ABaseController {

    @Resource
    private HomeService homeService;

    @GetMapping("/banners")
    public ResponseVO banners() {
        return getSuccessResponseVO(homeService.listBanners());
    }

    @GetMapping("/notices")
    public ResponseVO notices(Integer limit) {
        return getSuccessResponseVO(homeService.listNotices(limit));
    }

    @GetMapping("/notice/detail")
    public ResponseVO noticeDetail(String noticeId) {
        return getSuccessResponseVO(homeService.noticeDetail(noticeId));
    }
}
