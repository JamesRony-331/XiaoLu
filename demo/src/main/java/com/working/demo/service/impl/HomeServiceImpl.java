package com.working.demo.service.impl;

import com.working.demo.entity.po.BannerPO;
import com.working.demo.entity.po.NoticePO;
import com.working.demo.entity.vo.home.BannerVO;
import com.working.demo.entity.vo.home.NoticeVO;
import com.working.demo.exception.BusinessException;
import com.working.demo.mapper.HomeMapper;
import com.working.demo.service.HomeService;
import com.working.demo.utils.StringTools;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;

@Service
public class HomeServiceImpl implements HomeService {

    private static final DateTimeFormatter FORMATTER = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm");

    @Resource
    private HomeMapper homeMapper;

    @Override
    public List<BannerVO> listBanners() {
        List<BannerPO> banners = homeMapper.selectBannerList();
        List<BannerVO> result = new ArrayList<>();
        for (BannerPO banner : banners) {
            BannerVO vo = new BannerVO();
            vo.setId(banner.getId());
            vo.setTitle(banner.getTitle());
            vo.setImageUrl(banner.getImageUrl());
            vo.setLinkType(banner.getLinkType());
            vo.setLinkId(banner.getLinkId());
            result.add(vo);
        }
        return result;
    }

    @Override
    public List<NoticeVO> listNotices(Integer limit) {
        List<NoticePO> notices = homeMapper.selectNoticeList(limit);
        List<NoticeVO> result = new ArrayList<>();
        for (NoticePO notice : notices) {
            result.add(toNoticeVO(notice, false));
        }
        return result;
    }

    @Override
    public NoticeVO noticeDetail(String noticeId) {
        if (StringTools.isEmpty(noticeId)) {
            throw new BusinessException("公告ID不能为空");
        }
        NoticePO notice = homeMapper.selectNoticeByNoticeId(noticeId);
        if (notice == null) {
            throw new BusinessException("公告不存在或已下架");
        }
        return toNoticeVO(notice, true);
    }

    private NoticeVO toNoticeVO(NoticePO notice, boolean includeContent) {
        NoticeVO vo = new NoticeVO();
        vo.setId(notice.getId());
        vo.setNoticeId(notice.getNoticeId());
        vo.setTitle(notice.getTitle());
        vo.setContent(includeContent ? notice.getContent() : null);
        vo.setPublishTime(notice.getPublishTime());
        vo.setPublishTimeText(notice.getPublishTime() == null ? "" : FORMATTER.format(notice.getPublishTime()));
        return vo;
    }
}
